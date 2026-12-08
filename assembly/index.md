# Frame Assembly

!!! note "Draft"
    The assembly order and the fasteners on this page are assumed. They have not been checked on a real build.

## Intro

The purpose of this work instruction is to explain the assembly process for the frame. The frame is the `work-plate`, the four extrusions around it, the two Y linear rails, and the two Y motors.

Left and right are named from the front of the machine. The Y motors are at the back.

![The assembled frame with each part labeled](img/00-overview.png)

## Parts

| Part | Quantity |
| --- | --- |
| `work-plate` | 1 |
| `vslot-extrusion-20mmx80mmx600mm` | 2 |
| `vslot-extrusion-20mmx20mmx600mm` | 2 |
| `MGN12-600mm` | 1 |
| `MGN12H-550mm` | 1 |
| `y-gantry-endcap` | 2 |
| `y-motor-mounting-bracket` | 2 |
| `y-motor-mounting-plate` | 2 |
| `NEMA17-stepper` | 2 |

## Mount Y Extrusions

- Place the `work-plate` on the bench with the bent flanges pointing down
- Stand a `vslot-extrusion-20mmx80mmx600mm` on the left edge of the `work-plate`, with the 80 mm side vertical
	- The outer face of the extrusion is flush with the edge of the `work-plate`
	- The extrusion overhangs the `work-plate` by 40 mm at the front and 40 mm at the back
- Fasten the extrusion from below through the holes along the edge of the `work-plate` with `M5x8-bolt` and `M5-t-nut`
- Repeat for the right edge

![The two 20x80 extrusions above the work plate](img/01-y-extrusions.png)

## Add Front And Back Extrusions

- Slide a `vslot-extrusion-20mmx20mmx600mm` under the front ends of the two Y extrusions until it touches the front edge of the `work-plate`
	- The top of the extrusion is level with the top of the `work-plate`
- Fasten each end to the Y extrusion above it with an `M5x25-bolt` and `M5-t-nut`
- Repeat at the back with the second `vslot-extrusion-20mmx20mmx600mm`

![The front and back 20x20 extrusions next to the frame](img/02-crossbars.png)

## Install Linear Rails

- Place the `MGN12-600mm` rail on top of the left Y extrusion, centered over the top slot
- Place the `MGN12H-550mm` rail on top of the right Y extrusion
- Fasten each rail with an `M3x8-bolt` and `M3-t-nut` in every hole. Leave the bolts loose for now

	!!! info "The rails are tightened later, after the X gantry is installed, so the two rails end up parallel."

![The two linear rails above the Y extrusions](img/03-linear-rails.png)

## Install Y Gantry Endcaps

- Slide a `y-gantry-endcap` over the front end of the left Y extrusion
	- The endcap covers the top half of the end of the extrusion
- Fasten the endcap with an `M5x10-bolt` through the hole in its front face
- Repeat on the right Y extrusion

![The Y gantry endcap in front of the left Y extrusion](img/04-endcap.png)

## Install Y Motor Mounts

- Place a `y-motor-mounting-bracket` against the outer face of the left Y extrusion, flush with the back end
- Fasten the bracket to the side slots of the extrusion with 2x `M5x16-bolt` and `M5-t-nut`
- Place a `y-motor-mounting-plate` against the back end of the extrusion, with the motor opening on top and the flange pointing down
- Fasten the flange of the plate to the back face of the bracket with 2x `M3x8-bolt`
- Repeat on the right Y extrusion

![The Y motor mounting bracket and plate next to the back end of the left Y extrusion](img/05-motor-mount.png)

## Install Y Motors

- Lift a `NEMA17-stepper` up into the `y-motor-mounting-plate` from below, with the shaft pointing up through the opening
	- The connector on the motor faces away from the `work-plate`
- Fasten the motor to the plate from above with 4x `M3x8-bolt`
- Repeat on the right side

![The stepper motor below the Y motor mounting plate](img/06-motor.png)

## Quality Checks

- Both Y extrusions are flush with the left and right edges of the `work-plate`
- Each Y extrusion overhangs the `work-plate` by 40 mm at the front and at the back
- The front and back extrusions touch the edges of the `work-plate` and sit level with its top
- Both motor shafts point up
- The completed frame matches the image shown below

![The completed frame seen from the back](img/07-finished.png)
