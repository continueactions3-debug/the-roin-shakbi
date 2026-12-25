# C-29 Dashboard Wireframe

## Purpose
A first operational screen for the Four areas below. This is a structure only; no live values are shown until the source is connected and verified.

## Desktop layout
1. **Three Cores**
   - Core 1: port and inventory catalog
   - Core 2: Palu/Pantoloan corridor and vessel point map
   - Core 3: alerts, exceptions, and operational decisions
2. **HUB PALU status strip**
   - Stock movement exceptions
   - Daily coconut update freshness
   - Vessel/IMO registry completeness
   - Template sync status
3. **Central work panel**
   - Coconut in/out/balance table
   - Port corridor map
   - Competitor and weekly plan/actual panels
4. **Right audit rail**
   - source name
   - source timestamp
   - last verification
   - `CONNECTED` / `STRUCTURE ONLY` status

## Required names
Keep `Three Cores`, `IMO Ship Identification`, `THE ROIN NEXUS`, and `HUB PALU` unchanged.

## State labels
- `CONNECTED`: source row has been read and linked to a repository artifact.
- `STRUCTURE ONLY`: no live source is connected.
- `NEEDS SOURCE CHECK`: a source exists but its status or coordinates are not verified.
