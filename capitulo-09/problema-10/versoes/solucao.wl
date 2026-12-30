(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.10 · O Creme De Leite Na Balança *)

(* Dados *)
g = 9.8; h = 0.75; t = 2.0;

(* Cálculo *)
v = Sqrt[2*g*h];
mdot = 200/(t + v/g);
m = mdot*t;

(* Resultado *)
Print["v = ", NumberForm[v, {10, 3}], " m/s; vazão = ", NumberForm[mdot, {10, 2}],
  " g/s; creme = ", NumberForm[m, {10, 1}], " g"];

(* Gráfico *)
balanca[tt_] := mdot*tt + mdot*v/g;
recipiente[tt_] := mdot*tt;
Plot[{balanca[tt], recipiente[tt]}, {tt, 0, t},
  PlotStyle -> {RGBColor[0.06, 0.10, 0.14], RGBColor[0.51, 0.66, 0.73]},
  Filling -> {1 -> {2}}, FillingStyle -> RGBColor[0.86, 0.91, 0.93],
  PlotLegends -> {"leitura da balança", "creme no recipiente"},
  Epilog -> {RGBColor[0.88, 0.48, 0.12], PointSize[0.015], Point[{t, m}],
    Point[{t, 200}], Text["200 g", {t - 0.05, 203}],
    Text[ToString[NumberForm[m, {10, 0}]] <> " g", {t - 0.05, m - 14}]},
  Frame -> True, FrameLabel -> {"t (s)", "massa (g)"},
  PlotRange -> {Automatic, {0, 220}}, GridLines -> Automatic, ImageSize -> 500]
