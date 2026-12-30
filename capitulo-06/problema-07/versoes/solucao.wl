(* Problema 6.7 - Forca Dada por um Grafico *)

(* Dados *)
xs = {0, 2, 4, 6, 7};
Fs = {-2, -2, 2, 2, 0};
pontos = {2, 3, 4, 6, 7};

(* Interpolacao e trabalho acumulado *)
Finterp = Interpolation[Transpose[{xs, Fs}], InterpolationOrder -> 1];
W[xp_] := NIntegrate[Finterp[t], {t, 0, xp}];
v[xp_] := Sqrt[9 + W[xp]];

(* Resultado *)
Do[
  Print["x = ", xp, ": W = ", N[W[xp], 3], " J, v = ", N[v[xp], 4], " m/s"],
  {xp, pontos}
]
