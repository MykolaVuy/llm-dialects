<script setup lang="ts">
// One bar with two handles. The bar has a stretch for each priority and the handles stand on the borders,
// so they never cover each other: [2, 2] is the last stretch alone.
import { computed } from "vue";
import { Slider } from "antdv-next";
import type { PriorityRange } from "../types.ts";

const range = defineModel<PriorityRange>({ required: true });
const props = defineProps<{ names: string[]; from: string; to: string }>();

const borders = computed<number[]>({
    get: () => [range.value[0], range.value[1] + 1],
    set: ([low = 0, high = 0]) => { if (low < high) range.value = [low, high - 1]; },
});
const spoken = [(value: number) => props.names[value] ?? "", (value: number) => props.names[value - 1] ?? ""];
</script>

<template>
    <div>
        <Slider v-model:value="borders" range :min="0" :max="names.length" :step="1" :tooltip="{ open: false }"
                :aria-label-for-handle="[from, to]" :aria-value-text-formatter-for-handle="spoken" />
        <div class="stretches" aria-hidden="true">
            <span v-for="(name, value) in names" :key="value" :class="{ taken: value >= range[0] && value <= range[1] }">{{ name }}</span>
        </div>
    </div>
</template>

<style scoped>
.stretches { display: flex; margin-inline: 6px; }
.stretches span { flex: 1; text-align: center; color: var(--soft-ink); }
.stretches .taken { color: var(--ink); font-weight: 600; }
</style>
