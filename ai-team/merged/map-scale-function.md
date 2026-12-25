# Map Scale Function — Project C-29

**Status: Structure.** This documents intended map behavior; it does not claim the layers are connected or displaying live data.

## Layer visibility by zoom

| Zoom | Intended visibility |
| --- | --- |
| 4–6 | Ports and routes |
| 7–9 | Ports, routes, and warehouses appear |
| 10–11 | WH01–WH04 are fully visible |
| 12–14 | Suppliers become visible |

**Structure:** Zoom ranges specify when the layers should appear. They do not assert that source data is connected.

**Next step:** Connect verified layer sources and implement these visibility thresholds in the map.

## Extrusion

The display extrusion is defined as:

```text
extrusion_display = extrude_m × zoom_scale_factor
```

`extrude_m` comes from the layer style in [`../gemini/layer-style.json`](../gemini/layer-style.json). The zoom scale factor is not specified here and must be defined when map behavior is implemented; no factor or live extrusion is assumed.
