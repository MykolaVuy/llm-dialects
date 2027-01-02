<script setup lang="ts">
import { computed, onBeforeUnmount, reactive, ref, shallowRef, watch } from "vue";
import { Button, CheckboxGroup, ConfigProvider, InputNumber, Segmented, Select, Slider, Switch, Tag, theme as antTheme } from "antdv-next";
import Field from "./components/Field.vue";
import PrioritySlider from "./components/PrioritySlider.vue";
import { createBuilder } from "./builder/index.ts";
import { chooseLanguage, FIELDS, KINDS, readOptions, TOP_PRIORITY, withPrompt, writeOptions } from "./options.ts";
import type { Answer, Design, Dialect, Field as FieldName } from "./types.ts";

const props = defineProps<{ dialect: Dialect; design: Design; canLeave: boolean }>();
defineEmits<{ leave: [] }>();

const { languages, limits, defaults } = props.design;
const codes = Object.keys(languages);
// The design sets the order. A background that it does not name comes last, under its id.
const backgrounds = [...new Set([...Object.keys(props.design.backgrounds), ...props.dialect.backgrounds])]
    .filter(id => props.dialect.backgrounds.includes(id));
const params = new URLSearchParams(location.search);

// The language of the page and the background are independent: the language only suggests the first background.
const language = ref(chooseLanguage(params.get("ui"), navigator.languages || [], codes));
const t = computed(() => languages[language.value]!.texts);
const firstBackground = () => (backgrounds.includes(language.value) ? language.value : backgrounds[0]);
const settings = () => ({ backgrounds, background: firstBackground(), defaults });
const options = reactive(readOptions(params, settings()));
const reset = () => Object.assign(options, readOptions(new URLSearchParams(), settings()));

const number = (value = 0) => value.toLocaleString(language.value);
const choices = <T extends string>(values: T[], names: Record<string, string>) => values.map(value => ({ value, label: names[value] || value }));
const tagChoices = (taken: string[]) => choices(props.dialect.tags.filter(tag => !taken.includes(tag)), t.value.tags)
    .sort((a, b) => a.label.localeCompare(b.label, language.value));
const findByLabel = { filterOption: (text: string, option?: { label: string }) => !!option && option.label.toLowerCase().includes(text.toLowerCase()) };

// The right end of the slider means "no limit".
const tokens = computed({
    get: () => Math.min(options.maxTokens ?? limits.tokens.max, limits.tokens.max),
    set: value => { options.maxTokens = value >= limits.tokens.max ? null : value; },
});
const fields = computed<(FieldName | "origin")[]>({
    get: () => [...FIELDS.filter(field => !options.drop.includes(field)), ...(options.origin ? ["origin" as const] : [])],
    set: chosen => {
        options.drop = FIELDS.filter(field => !chosen.includes(field));
        options.origin = chosen.includes("origin");
    },
});
// A bundle needs at least one kind, so the last one cannot be switched off.
const kindChoices = computed(() => choices(KINDS, t.value.kindNames)
    .map(choice => ({ ...choice, disabled: options.kinds.length === 1 && options.kinds[0] === choice.value })));

const result = shallowRef<Answer | null>(null);
const pending = ref(true);
const builder = createBuilder(answer => {
    pending.value = false;
    result.value = answer;
});
let timer: ReturnType<typeof setTimeout>;
function update() {
    const chosen = writeOptions(props.dialect.id, options);
    history.replaceState(null, "", "?" + new URLSearchParams([...chosen, ...(options.prompt ? [["prompt", "1"]] : []), ["ui", language.value]]));
    return chosen;
}
function build() {
    builder.build(update().map(([name, value]) => `--${name}=${value}`));
}
watch(options, () => {
    pending.value = true;
    clearTimeout(timer);
    timer = setTimeout(build, 200);
});
watch(language, () => {
    document.documentElement.lang = language.value;
    document.title = t.value.title;
}, { immediate: true });
watch(language, update);
build();

const prompt = computed(() => props.design.prompts?.[options.background ?? ""]);
const text = computed(() => {
    const bundle = result.value?.text || "";
    return bundle && options.prompt && prompt.value ? withPrompt(bundle, prompt.value) : bundle;
});
const ready = computed(() => Boolean(text.value) && !pending.value);
const problem = computed(() => {
    const { failure, error, entries } = result.value || {};
    if (failure) return t.value.notStarted + " " + failure;
    if (error) return t.value.wrong + " " + error;
    return entries === 0 ? t.value.empty : "";
});

const copied = ref("");
async function copy() {
    try {
        await navigator.clipboard.writeText(text.value);
        copied.value = t.value.copied;
    } catch {
        copied.value = t.value.notCopied;
    }
    setTimeout(() => { copied.value = ""; }, 2500);
}
function save() {
    // JSON with a prompt around it is no longer JSON.
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([text.value], { type: "text/plain;charset=utf-8" }));
    link.download = [props.dialect.id, options.background].filter(Boolean).join("-") + (options.format === "json" && !(options.prompt && prompt.value) ? ".json" : ".txt");
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

const night = matchMedia("(prefers-color-scheme: dark)");
const dark = ref(night.matches);
const follow = (event: MediaQueryListEvent) => { dark.value = event.matches; };
night.addEventListener("change", follow);
const theme = computed(() => ({
    algorithm: dark.value ? antTheme.darkAlgorithm : antTheme.defaultAlgorithm,
    ...props.design.theme(dark.value),
}));
onBeforeUnmount(() => {
    clearTimeout(timer);
    builder.stop();
    night.removeEventListener("change", follow);
});
</script>

<template>
    <ConfigProvider :theme="theme" :locale="languages[language]!.locale">
        <div class="page" :class="'dialect-' + dialect.id">
            <header>
                <component :is="design.picture" class="picture" aria-hidden="true" />
                <div class="intro">
                    <h1>{{ t.name }}</h1>
                    <p>{{ t.lead }}</p>
                </div>
                <nav>
                    <Button v-if="canLeave" @click="$emit('leave')">{{ t.otherDialect }}</Button>
                    <Segmented v-if="codes.length > 1" v-model:value="language" :aria-label="t.language"
                               :options="codes.map(code => ({ value: code, label: languages[code]!.name }))" />
                </nav>
            </header>

            <main>
                <form @submit.prevent>
                    <div class="pair">
                        <Field v-if="backgrounds.length > 1" :label="t.background" :help="t.backgroundHelp">
                            <Segmented v-model:value="options.background" block :aria-label="t.background"
                                       :options="choices(backgrounds, design.backgrounds)" />
                        </Field>
                        <Field :label="t.format">
                            <Segmented v-model:value="options.format" block :aria-label="t.format"
                                       :options="choices(['text', 'json'], t.formatNames)" />
                        </Field>
                    </div>

                    <Field :label="t.priority" :help="options.priority[1] < TOP_PRIORITY ? t.priorityHelp : ''">
                        <PrioritySlider v-model="options.priority" :names="t.priorityNames" :from="t.priorityFrom" :to="t.priorityTo" />
                    </Field>

                    <Field :label="t.tokens" :value="options.maxTokens === null ? t.noLimit : t.upTo + ' ' + number(options.maxTokens)">
                        <Slider v-model:value="tokens" :min="limits.tokens.min" :max="limits.tokens.max" :step="limits.tokens.step"
                                :tooltip="{ open: false }" :aria-label-for-handle="t.tokens" />
                    </Field>

                    <div class="switches">
                        <label><Switch v-model:checked="options.clean" />{{ t.clean }}</label>
                        <label><Switch v-model:checked="options.serious" />{{ t.serious }}</label>
                    </div>

                    <Field for="include" :label="t.include" :help="t.includeHelp">
                        <Select id="include" v-model:value="options.include" mode="multiple" allow-clear :show-search="findByLabel"
                                :placeholder="t.includeNothing" :options="tagChoices(options.exclude)" />
                    </Field>
                    <Field v-if="options.include.length > 1" :label="t.match">
                        <Segmented v-model:value="options.match" block :aria-label="t.match"
                                   :options="choices(['any', 'all'], t.matchNames)" />
                    </Field>
                    <Field for="exclude" :label="t.exclude">
                        <Select id="exclude" v-model:value="options.exclude" mode="multiple" allow-clear :show-search="findByLabel"
                                :placeholder="t.excludeNothing" :options="tagChoices(options.include)" />
                    </Field>

                    <Field :label="t.kinds">
                        <CheckboxGroup v-model:value="options.kinds" :options="kindChoices" />
                    </Field>
                    <Field :label="t.fields">
                        <CheckboxGroup v-model:value="fields" :options="choices([...FIELDS, 'origin'], t.fieldNames)" />
                    </Field>
                    <Field v-if="fields.includes('examples')" for="max-examples" :label="t.maxExamples">
                        <InputNumber id="max-examples" v-model:value="options.maxExamples" :min="0" :precision="0"
                                     :placeholder="t.allExamples" />
                    </Field>

                    <Field v-if="options.maxEntities !== null || options.share" :label="t.fromLink">
                        <div>
                            <Tag v-if="options.maxEntities !== null" closable @close="options.maxEntities = null">
                                {{ t.maxEntities }} {{ options.maxEntities }}</Tag>
                            <Tag v-if="options.share" closable @close="options.share = ''">{{ t.share }} {{ options.share }}</Tag>
                        </div>
                    </Field>
                    <div v-if="prompt" class="field">
                        <div class="switches">
                            <label><Switch v-model:checked="options.prompt" />{{ t.prompt }}</label>
                        </div>
                        <p v-if="options.prompt" class="help">{{ t.promptHelp }}</p>
                    </div>
                    <Button @click="reset">{{ t.reset }}</Button>
                </form>

                <section :aria-label="t.result" :aria-busy="pending">
                    <div class="result-head">
                        <h2>{{ t.result }}</h2>
                        <p v-if="text" class="size">
                            <span>{{ t.entries }} <b>{{ number(result?.entries) }}</b></span>
                            <span>{{ t.tokensShort }} <b>~{{ number(result?.tokens) }}</b></span>
                        </p>
                        <div class="actions">
                            <Button type="primary" :disabled="!ready" @click="copy">{{ copied || t.copy }}</Button>
                            <Button :disabled="!ready" @click="save">{{ t.download }}</Button>
                        </div>
                    </div>
                    <p class="status" role="status">{{ result ? problem : t.loading }}</p>
                    <pre v-if="text" :class="{ old: pending }" tabindex="0">{{ text }}</pre>
                </section>
            </main>

            <footer>
                <a href="https://github.com/MykolaVuy/llm-dialects" target="_blank" rel="noopener">{{ t.repository }}</a>
                <a :href="`https://github.com/MykolaVuy/llm-dialects/tree/main/dialects/${dialect.id}`" target="_blank" rel="noopener">{{ t.about }}</a>
            </footer>
        </div>
    </ConfigProvider>
</template>
