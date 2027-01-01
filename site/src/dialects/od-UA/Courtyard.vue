<template>
    <svg viewBox="0 0 720 300" preserveAspectRatio="xMaxYMid slice">
        <!-- window with shutters, and the cat who runs the courtyard -->
        <g transform="translate(470 92)">
            <path d="M14 20h150v176H14z" class="shade" />
            <path d="M34 0h96v160H34z" class="glass" />
            <path d="M34 0h96v160H34zM82 0v160M34 52h96" class="frame" />
            <path d="M-16 0h48v160h-48zM132 0h48v160h-48z" class="shutter" />
            <path d="M-8 12h32M-8 26h32M-8 40h32M-8 54h32M-8 68h32M-8 82h32M-8 96h32M-8 110h32M-8 124h32M-8 138h32
                     M140 12h32M140 26h32M140 40h32M140 54h32M140 68h32M140 82h32M140 96h32M140 110h32M140 124h32M140 138h32" class="slats" />
            <path d="M-24 160h212v14H-24z" class="sill" />
            <path d="M62 160c-6-26 4-46 18-54l-3-20 12 9h12l12-9-2 24c12 12 16 32 10 50z" class="cat" />
            <path d="M116 154c24 4 34-4 30-24" class="tail" />
            <path d="M88 101h.1M102 101h.1" class="eyes" />
        </g>
        <!-- the washing line -->
        <path d="M-10 46Q330 128 730 30" class="rope" />
        <g transform="translate(54 62) rotate(7)">
            <path d="M0 0h88v128H0z" class="shade" transform="translate(8 10)" />
            <path d="M0 0h88v128q-22-8-44 0T0 128z" class="sheet" />
        </g>
        <g transform="translate(180 82) rotate(4)">
            <path d="M34 0h56l38 22-14 30-16-8v84H26V44l-16 8L-4 22z" class="shade" transform="translate(8 10)" />
            <path id="vest" d="M34 0q28 20 56 0l38 22-14 30-16-8v84H26V44l-16 8L-4 22z" class="sheet" />
            <clipPath id="vest-shape"><use href="#vest" /></clipPath>
            <path d="M-10 28h150M-10 44h150M-10 60h150M-10 76h150M-10 92h150M-10 108h150M-10 124h150" class="stripes" clip-path="url(#vest-shape)" />
        </g>
        <g transform="translate(346 88)">
            <path d="M0 0h26v54q0 10 10 12l16 4q10 4 6 14-3 8-14 8H18Q0 92 0 74z" class="sock" />
            <path d="M0 10h26" class="sock-line" />
        </g>
        <!-- a goby, drying next to the washing like everything else -->
        <g transform="translate(420 83)">
            <path d="M8 0q-16 10-12 24 6 6 10 8-14 20-12 44 2 26 14 34 14-8 16-34 2-24-10-44 6-2 10-8Q28 10 8 0z" class="fish" />
            <path d="M2 92h.1" class="eye" />
            <path d="M-4 66l-12 12 12 2zM22 66l12 12-12 2z" class="fish" />
        </g>
        <path d="M66 58v14M136 66v14M214 76v14M268 78v14M352 80v14M368 79v14M426 75v14" class="pegs" />
    </svg>
</template>

<style scoped>
svg {
    --wood: light-dark(#1d6b57, #17463f); --cloth: light-dark(#ffffff, #c9d4ec); --tomato: light-dark(#d8412f, #b53f38);
}
.shade { fill: #0002; }
.glass { fill: light-dark(#234a78, #ffd271); }
.frame { fill: none; stroke: var(--cloth); stroke-width: 6; }
.shutter { fill: var(--wood); }
.slats { stroke: #0003; stroke-width: 4; }
.sill { fill: var(--cloth); }
.cat { fill: light-dark(#1b1d28, #0d1226); }
.tail { fill: none; stroke: light-dark(#1b1d28, #0d1226); stroke-width: 9; stroke-linecap: round; }
.eyes { stroke: #ffd94a; stroke-width: 5; stroke-linecap: round; }
.rope { fill: none; stroke: light-dark(#6b4512, #93a0c4); stroke-width: 3; }
.sheet { fill: var(--cloth); }
.stripes { stroke: #15489a; stroke-width: 6; }
.sock { fill: var(--tomato); }
.sock-line { stroke: #fff; stroke-width: 6; }
.fish { fill: light-dark(#7b5a34, #6c6f92); }
.eye { stroke: #fff; stroke-width: 6; stroke-linecap: round; }
.pegs { stroke: light-dark(#8a5a1c, #d8b377); stroke-width: 6; stroke-linecap: round; }
</style>
