// Everything the page needs to know about the Odesa dialect, apart from the data itself.
import ruLocale from "antdv-next/locale/ru_RU";
import ukLocale from "antdv-next/locale/uk_UA";
import "@fontsource/fira-sans-extra-condensed/800.css";
import type { Design } from "../../types.ts";
import Courtyard from "./Courtyard.vue";
import "./style.css";
import prompts from "./prompts.ts";
import ru from "./texts.ru.ts";
import uk from "./texts.uk.ts";

export default {
    languages: {
        uk: { name: "Одеська", texts: uk, locale: ukLocale },
        ru: { name: "Одесский", texts: ru, locale: ruLocale },
    },
    backgrounds: { uk: "Український", ru: "русский" },
    prompts,
    defaults: { priority: [1, 2] },
    limits: { tokens: { min: 1000, max: 40000, step: 500 } },
    picture: Courtyard,
    theme: dark => {
        const blue = dark ? "#6ea3ea" : "#15489a", soft = dark ? "#aab6cf" : "#4b5975";
        return {
            token: {
                colorPrimary: blue,
                colorInfo: blue,
                colorTextBase: dark ? "#eaf0fa" : "#14233f",
                colorTextPlaceholder: soft,
                colorBgBase: dark ? "#111a2e" : "#ffffff",
                fontFamily: '"Rubik Variable", system-ui, sans-serif',
                fontSize: 16,
                controlHeight: 40,
                borderRadius: 4,
            },
            components: {
                Segmented: { itemColor: soft },
                Slider: { trackBg: blue, trackHoverBg: blue, handleColor: blue, railBg: dark ? "#33405f" : "#d5deee" },
            },
        };
    },
} satisfies Design;
