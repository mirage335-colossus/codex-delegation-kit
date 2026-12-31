Please provide an at-a-glance, intuitive graphical visualization of the notably significant latest code changes, the architecture of the new code, the architecture of the neighboring surrounding code it interfaces with, and what the new code does.

This should be viewable directly in the chat, not saved in the repository. Rich graphics preferred instead of ASCII art diagrams.

Something like a visual diff, emphasizing notable changes at functional code boundaries.

Reclaiming the larger vision processing and visual workspace rather than strictly limited effective short term memory of wetware neural networks (ie. the user's brain) is the goal of this visualization.

Rather than expecting the user to read slop code produced by vibe coding, the functionality and boundaries, etc, are illustrated visually instead.

It is hoped this can also expand to rapid adequate user control of development using less intuitive but more AI agent suitable programming languages.

What the old code did is not important. To avoid confusion and distraction, nothing about the old code should be shown or mentioned.

The significant functionality of the new code and its context should be completely explained until reaching functional code boundaries the new code is unconcerned with.

**Input → Processing → Output.**

The functionality, how the new code does what it does, what goes in, what goes out, is what is important.

- A central box may represent a fragment of new code. Boxes connected to it provide inputs or receive outputs.
- The connection between boxes is where the actual function calls, parameters, etc, should be enumerated. Only at functional boundaries should function calls be mentioned and explained.
- Actual source code filenames should be shown.
- There may be multiple central boxes if the new code implements multiple distinct Input-Processing-Output functionalities.
- Data objects passed between boxes, and significant data objects within central boxes, should be illustrated. Particularly for OOP C++, object declarations, their data members, relationships, ownership, etc, may benefit from visualization.

Explanation should be as visual as possible. Avoid explaining code in prose. A function name or data object declaration may be used as a title. A ring buffer may be shown as a literal ring.

**The illustrations themselves should explain how the processing works.** The contents of a data object, how those contents are organized, accessed, transformed, accumulated, consumed, etc, should be illustrated as appropriate.

Visualizations should not be disjointed unless functionally separate. A data object illustration may be placed in a box and connected by a line as a graphical callout within the processing flow.

**Connectedness, causality and life cycle should be emphasized visually.**

**Particularly important is what processing of some data achieves for the processing of other data.** For example, information obtained from later observations may permit improved processing of earlier observations still retained in memory, or determine how subsequent observations will be processed. Such relationships should themselves be illustrated.

Please use a representative worked example, illustrated throughout the processing flow. Follow the same example from input through intermediate processing to output, visually showing what happens to the actual data at each significant stage.

For example, signal processing may be illustrated with waveforms, spectra, time intervals, individual samples, etc, showing the signal as it progresses through processing. A buffer may be illustrated showing which portions are occupied, what is being written, what is being retained, what is being released, etc.

**Illustrating the same data before and after particular processing, aligned for direct visual comparison, may be especially useful.**

Particular portions of the illustrated data may be magnified and visually connected to more detailed illustrations of the processing performed on those portions.

If there are notable processing capabilities for other distinct inputs or situations, these should also be illustrated. A brief minimalist point-by-point illustrated list can be used, preferably grouped together in one area and visually connected to the relevant processing stages.

**Prefer a single integrated graphic, including the alternate examples. Organize the presentation according to the functional relationships between the things illustrated.**

The architectural overview, worked example, data objects, intermediate processing, timing, etc, should ordinarily all be part of the same connected illustration. Avoid separately illustrating the same functionality from multiple perspectives when these perspectives can be combined.

**The user will likely simply read through the presentation.** Avoid tabs, slides, expandable sections, or requiring interaction to see significant information. Genuinely separate functionalities may be presented as separate illustrations continuing down the page.

Avoid redundancy, peripheral information, test results, benchmarks, etc, unless particularly significant to understanding the functionality itself.

Please verify the illustrations against the actual implementation, including capacities, proportions, numerical examples, processing order, conditional behavior, etc. Distinguish illustrative data from actual measurements.

Keep the overall visualization concise, intuitive, and easy to follow at a glance.

**Prefer achieving conciseness through effective graphical representation, integration of related illustrations, elimination of redundancy and omission of insignificant details, without sacrificing understanding of the significant functionality.**

### Presentation format

**First design the visualization without regard to the presentation format of the chat.** Choose the graphical representations, composition, relative placement, proportions, visual relationships, etc, most appropriate to explaining the actual code.

Then adapt that visualization to the chat using the native `visualize:visualize` skill, with inline HTML and SVG graphics, integrating visually with the ongoing chat, inheriting its typography, colors, light/dark theme, etc, and adapting to the available chat width.

Preserve the specifically designed graphical composition, visual relationships, information density and explanatory detail during this adaptation. Custom graphical representations appropriate to the particular processing being illustrated are encouraged.

**The presentation format should accommodate the visualization. The visualization should not be compromised to accommodate the presentation format.**

Only the final adapted visualization needs to be presented.
