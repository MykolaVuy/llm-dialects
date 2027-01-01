<script setup lang="ts">
defineProps<{ label: string; help?: string; value?: string; for?: string }>();
</script>

<template>
    <div class="field">
        <div class="field-label">
            <component :is="$props.for ? 'label' : 'span'" :for="$props.for">{{ label }}</component>
            <output v-if="value">{{ value }}</output>
        </div>
        <slot />
        <p v-if="help" class="help">{{ help }}</p>
    </div>
</template>
