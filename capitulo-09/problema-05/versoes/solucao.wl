(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.5 · Uma Bola Contra Duas *)

(* Dados *)
rVals = Subdivide[0.05, 4, 399];   (* r = m/m' *)

(* Cálculo *)
v1a[rr_] := (rr - 1)/(rr + 1);
v3fun[rr_] := 2*rr/(rr + 1);
v1fun[rr_] := If[rr > 1, v1a[rr]^2, v1a[rr]];
v2fun[rr_] := If[rr > 1, 2*rr*(rr - 1)/(rr + 1)^2, 0];

v1List = v1fun /@ rVals;
v2List = v2fun /@ rVals;
v3List = v3fun /@ rVals;

(* Resultado *)
Print["m/m' = 2: v1 = ", NumberForm[v1fun[2.0], {10, 4}], ", v2 = ",
  NumberForm[v2fun[2.0], {10, 4}], ", v3 = ", NumberForm[v3fun[2.0], {10, 4}],
  " (unidades de v)"];

(* Gráfico *)
ListLinePlot[{Transpose[{rVals, v1List}], Transpose[{rVals, v2List}],
   Transpose[{rVals, v3List}]},
  PlotStyle -> {RGBColor[0.51, 0.66, 0.73], RGBColor[0.29, 0.43, 0.50],
    RGBColor[0.06, 0.10, 0.14]},
  PlotLegends -> {"partícula m", "m' do meio", "última m'"},
  Frame -> True, FrameLabel -> {"m / m'", "velocidade final / v"},
  GridLines -> Automatic, ImageSize -> 500]
