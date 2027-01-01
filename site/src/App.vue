<script setup lang="ts">
// Picks the dialect and loads its folder: texts, colours, picture and settings.
import { computed, ref, shallowRef, watchEffect } from "vue";
import dialects from "virtual:dialects";
import Builder from "./Builder.vue";
import type { Design } from "./types.ts";

const folders = import.meta.glob<{ default: Design }>("./dialects/*/index.ts");
const asked = new URLSearchParams(location.search).get("dialect");
const chosen = ref(dialects.length === 1 ? dialects[0]!.id : dialects.find(({ id }) => id === asked)?.id);
const dialect = computed(() => dialects.find(({ id }) => id === chosen.value));
const design = shallowRef<Design | null>(null);
const failure = ref("");

watchEffect(async () => {
    const id = chosen.value;
    design.value = null;
    if (!id) return;
    try {
        const loaded = (await folders[`./dialects/${id}/index.ts`]!()).default;
        if (id === chosen.value) design.value = loaded;
    } catch (e) {
        failure.value = String(e);
    }
});

function leave() {
    history.replaceState(null, "", location.pathname);
    chosen.value = undefined;
}
</script>

<template>
    <Builder v-if="design && dialect" :key="chosen" :dialect="dialect" :design="design"
             :can-leave="dialects.length > 1" @leave="leave" />
    <main v-else-if="!chosen" class="chooser">
        <h1>LLM Dialects</h1>
        <button v-for="{ id, name, description } in dialects" :key="id" type="button" @click="chosen = id">
            <strong>{{ name }}</strong><span>{{ description }}</span>
        </button>
    </main>
    <p v-else-if="failure" class="chooser" role="alert">{{ failure }}</p>
</template>
