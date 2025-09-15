
# Function Node Maps (Blueprint Flow)

> These flows match the functions created in **BP_DungeonManager**.  
> Wire nodes in the same order and names; keep all random calls as “...from Stream”.

## Variables (BP_DungeonManager)
- TileWorldSize (float, 400)
- GridWidthTiles (int, 80)
- GridHeightTiles (int, 80)
- RoomCount (int, 12)
- MinRoomSizeTiles (int, 4)
- MaxRoomSizeTiles (int, 10)
- CorridorWidthTiles (int, 1)
- Seed (int, 12345)
- SpawnOnBeginPlay (bool, true)
- DebugDraw (bool, false)

- RandomStream (Random Stream)
- Rooms (Array<SRoom>)
- Edges (Array<SEdge>)
- Occupancy (Array<bool>)

---

## Event BeginPlay
```mermaid
flowchart TD
  A[Event BeginPlay] --> B{SpawnOnBeginPlay?}
  B -- Yes --> C[Call GenerateDungeon]
  B -- No --> D[Return]
```

## GenerateDungeon
```mermaid
flowchart TD
  A[GenerateDungeon] --> B[Clear Rooms, Edges]
  B --> C[Resize Occupancy (GW*GH)->false]
  C --> D[Clear ISMs: Floor/Corridor/Wall/Door]
  D --> E[Make Random Stream(Seed)]
  E --> F[PlaceRooms]
  F --> G[BuildConnectivity]
  G --> H[ForEach Edge → CarveCorridorBetween]
  H --> I[SpawnTiles]
  I --> J{DebugDraw?}
  J -- Yes --> K[Draw debug boxes/lines]
  J -- No --> L[Return]
```

## PlaceRooms
```mermaid
flowchart TD
  A[PlaceRooms] --> B[Loop i=0..RoomCount-1]
  B --> C[W=RandIntRangeFromStream(Min,Max)]
  C --> D[H=RandIntRangeFromStream(Min,Max)]
  D --> E[Loop Try=0..63]
  E --> F{First room?}
  F -- Yes --> G[Pick center-biased Origin]
  F -- No --> H[Pick random Anchor from Rooms; Origin=Anchor+Offset]
  G --> I[Clamp Origin to bounds]
  H --> I
  I --> J{RectInBounds AND AreaFree?}
  J -- Yes --> K[MarkArea Occupied]
  K --> L[Compute Center; Make SRoom; Add to Rooms]
  L --> M[Break Try loop]
  J -- No --> E
  M --> N[Continue i]
```

## BuildConnectivity (Prim-like MST)
```mermaid
flowchart TD
  A[BuildConnectivity] --> B{Rooms<2?}
  B -- Yes --> C[Return]
  B -- No --> D[Connected=[0]; Unconnected=[1..N-1]]
  D --> E{Unconnected not empty}
  E -- Yes --> F[Find nearest pair (c in Connected, u in Unconnected)]
  F --> G[DoorA=PickDoorToward(Room[c],Room[u].Center)]
  G --> H[DoorB=PickDoorToward(Room[u],Room[c].Center)]
  H --> I[DoorB.Facing=Opposite(DoorA.Facing)]
  I --> J[Edges.Add(From=c,To=u,DoorA,DoorB)]
  J --> K[Move u->Connected]
  K --> E
  E -- No --> L[Return]
```

## CarveCorridorBetween
```mermaid
flowchart TD
  A[CarveCorridorBetween(Edge)] --> B[A=DoorA.Cell, B=DoorB.Cell]
  B --> C[Cells=LPath(A,B)]
  C --> D[CarvePath(Cells)]
  D --> E[Add DoorA/ DoorB into respective Rooms.Doors]
  E --> F[Edge.Path=Cells]
```

## LPath (with corridor width)
```mermaid
flowchart TD
  A[LPath(A,B)] --> B{RandBoolFromStream}
  B -- true --> C[Step X from A.X->B.X, add width]
  C --> D[Then step Y A.Y->B.Y, add width]
  B -- false --> E[Step Y, add width]
  E --> F[Then step X, add width]
  D --> G[Return Cells]
  F --> G
```

## SpawnTiles (ISM)
```mermaid
flowchart TD
  A[SpawnTiles] --> B[ForEach Room]
  B --> C[For each cell in room area → FloorISM.AddInstance(GridToTransform)]
  C --> D[DoorCells = Room.Doors.Cells]
  D --> E[For each perimeter cell]
  E --> F{Is Door?}
  F -- Yes --> G[DoorFrameISM.AddInstance(GridToTransform(cell, FacingYaw))]
  F -- No --> H[WallISM.AddInstance(GridToTransform(cell))]
  A --> I[ForEach Edge.Path cell → CorridorISM.AddInstance(GridToTransform)]
```

## Helper: FacingToYaw
- North→0°, East→90°, South→180°, West→270°
