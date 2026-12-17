# Bicycle Station · Repair desk

A rider with a bike problem needs language for a call and a clear way to reach the shop. The main Services button on the official site reaches the repair page. The footer’s Services link goes to Brands, and the fixed-width page makes the repair journey harder to use on a phone. This concept keeps the official Services, Brands and About destinations and puts calling, hours and directions one action away. The shop’s published description supplies the tune-up details. The bicycle is illustrative.

## Design decisions

- The DesignWhich Project Design Standard v1.2.0 and the portfolio’s proof-led opening put the action next to the evidence. Selecting a repair area changes the image marker, the example call and the 3D highlight. The Call button follows the example without a long blank gap.
- The repair choices sit on a yellow work slip against a paper canvas. Using a single lead hue against a deep field follows the structure described by Pinterest's [pink and orange staircase](https://www.pinterest.com/pin/703756179816612/) and [marbled color study](https://www.pinterest.com/pin/8092474326769366/). The [guide](https://guide.pinterest.com/design/bright-colors-that-go-well-together/) was available and the direct Pin pages returned access errors.
- [Apple’s MacBook Air page](https://www.apple.com/macbook-air/) informed a single product view and progressive detail. Blender supplies both the still and the 391 KiB GLB of an orange commuter bicycle. Three.js loads only when a visitor expands the inspection.
- The Impeccable review covered heading wrap, phone placement, caption wrap at 320 px and whether the image taught the same state as the controls. The first draft had a gap between the prompt and phone, and the 3D caption wrapped to two lines. The revised draft keeps the call next to the prompt and sets the disclosure on one line at 320 px.

## Foundations

| Role | Value |
| --- | --- |
| Paper | `#eae5d6` |
| Ink and figure frame | `#121b36` |
| Yellow work slip and markers | `#f5cb62` |
| Warm text accent | `#992e16` |
| Focus | `#253f88` or ticket yellow on ink |
| Type | Self-hosted DM Sans for text and controls, monospace for coordinates and part names |
| Control size | 44 px minimum height |

The desktop work slip and figure share one frame. Below 760 px they stack with the repair choices and phone ahead of the model. Pressed choices use filled ink and `aria-pressed`. Live text describes the selected area. The illustration stays in place if WebGL fails. There is no automatic rotation. The model turns only on command. The official services and phone links are available without JavaScript.

## Alternate review direction

The address, hours, call and directions sit at the top in a two-column shop sign on desktop and a single stack below 700 px. The repair guide follows a direct official Services link. The design uses cream `#f5f3eb`, ink `#211d19` and brick `#9f281a`. The original model and the text prompts retain their controls, pressed states and fallback.
