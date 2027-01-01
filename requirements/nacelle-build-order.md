# Nacelle: order of the 3D parts

**Draw the splitter nose first.** It makes the hand-over, and its shape follows directly from the table: change one Mach number and it moves.

## Rules for every part

- One skeleton part holds the axes, the planes and the flow lines. Every other part takes its geometry from it.
- Parameters keep the symbols of [nacelle-parameters.tsv](nacelle-parameters.tsv). Only inputs (marks S and E) are edited by hand. `python calc/nacelle.py update` refills the C rows, then the model reads the table.
- x goes aft from the ramp tip, y goes down from the vehicle skin, z is the width.

## Order

| # | Part | Main parameters | What it shows |
|---|---|---|---|
| 0 | Skeleton | x_, y_ rows, W_d, H_c | formulas, design table, published geometry |
| 1 | **Splitter nose** | L_sp, th_2, th_3, W_d, d_sp | wedge pad, shell, rib pattern, hinge lugs, fillets |
| 2 | Ramps 1 and 2 | x_r2, y_r2, x_tl, d_r2 | pad, stiffener pattern, hinge line |
| 3 | Cowl and flap | x_lip, r_lip, th_c, d_cf, h_th | sharp lip with a given radius, draft, cooling holes |
| 4 | Side walls | t_sd, a_sw, H_n | sketch on skeleton lines, swept edge, pockets |
| 5 | Turbojet inlet duct | h_tl, W_d, D_face, x_tl, x_face, a_diff | multi-section solid, rectangle to circle, then shell |
| 6 | Turbojet envelope | D_tj, L_tj, L_ab, y_ax | shaft; space reserved, not an engine design |
| 7 | Isolator and burner | h_th, L_iso, h_ce, a_cb, L_cb, n_web, n_inj | draft, shell, web, injector pattern on two rows |
| 8 | Cooling channels | burner walls, t_web | rib and slot along a curve, large pattern |
| 9 | Frames | h_frd, b_cap, t_cap, p_fr, n_fr | I profile swept round the duct, pattern driven by n_fr |
| 10 | Nozzle transition | D_tj, W_d, L_tr | multi-section solid, circle to rectangle |
| 11 | Nozzle flap | L_fl, a_fl, d_fl, h_8 | pad, ribs, hinge, travel limits |
| 12 | Expansion ramp | L_rp, a_r0, a_r9, h_up, h_9 | spline with end tangents, thick surface, stiffeners |
| 13 | Diverter and pylon | h_dv, x_pf, x_pr, d_pin, g_py | lugs, bores, slot for heat growth, draft |

Model the flow surfaces first, then give them thickness outwards. The air sees the table, not the metal.

## Why the splitter first

- **It uses most of Part Design in one piece:** pad, draft, shell, rib, pattern, hole, fillet.
- **It can be checked at once:** length 4 409 mm, wedge 7°, travel 6.3°, all from the table.
- **It tells the story:** open at Mach 2.5, shut at Mach 3.0.
- **It exposes the hard question early:** a 7° wedge is only millimetres thick at the tip, in air at 1 051 K.

Second showcase: the turbojet inlet duct (part 5), for its rectangle to circle loft.

## Checks after each part

1. Measure three dimensions and compare them with the table.
2. Move H_c from 2 800 to 3 000 mm, update, rebuild without an error, go back.
3. Turn each flap through its full travel and look for clashes.

## Not in this first level

Actuators, seals, pipes, injector detail and turbojet internals. Plate thicknesses are also missing from the table: they need a stress and heat calculation first.
