# Visual vocabulary

This example applies the [visual vocabulary and layout rules](../specification/visual-system.md) to a UI library's public contract. Component names, scales, and values are illustrative.

## Decide what the caller is choosing

| Situation | A valid design |
| --- | --- |
| An ordinary content box comes in different densities. | Expose one box with constrained size or density variants. The grouping behavior remains consistent. |
| A roomy box supports a media slot that a compact box omits. | Constrain the supported combinations on one component, or expose narrower components with their own variants. Either design can share rendering internally. |
| A confirmation surface has focus containment, a title, and explicit outcomes. | Expose a confirmation component or an explicitly typed confirmation choice with its own contract. A size setting alone cannot express this change of interaction. |
| An editor pane expands and the box should fill it. | Select the library's approved fill behavior. The caller can make this choice for any supported size. |
| A workspace needs a navigation sidebar or a 16:9 media thumbnail. | Expose a semantic sidebar role or constrained aspect-ratio media frame in the UI system rather than accepting arbitrary pixel widths. |
| An action displays an icon without visible text. | Require a meaningful accessible label in the icon-only contract so missing labels are rejected automatically. |

## Resolve values within the design foundation

Share a token, scale, or calculation when its uses are intended to change together; use independent tokens for values that need to vary separately, even when they happen to match in one theme. A component's default variant and a calculation's baseline serve separate purposes—couple them only when intentional.

- **Size and spacing.** A library can make Medium the default and select Small, Medium, and Large padding from shared spacing steps of 8, 12, and 16 while sharing a border width and corner radius. Changing Medium from 12 to 16 updates Medium's mapping alone, whereas changing a shared token updates every consumer that intentionally references it. Density settings can scale spacing when desired, while typography responds independently to user text settings and box dimensions follow content and layout.
- **Color and motion.** A foundation can use fixed palette entries in one theme and a calculated palette in another while resolving the same semantic roles (`surface`, `text on surface`, `danger`). Evaluate contrast on resolved foreground/background pairs across themes and states (see the [worked project-editor claim](project-editor.md#worked-conformance-claim)). Reduced motion can select a dedicated transition serving the same interaction with its own timing.

## Give shared icons a semantic role

An application requests the delete icon role on the approved action and supplies the meaningful accessible label “Delete project” when the control has no visible text. The desktop and touch libraries can resolve the role to different glyphs. The icon is part of their vocabulary. A project photo or other domain media can still pass through a suitable content slot.
