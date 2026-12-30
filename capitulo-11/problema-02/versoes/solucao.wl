(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.2 · Dipolo Num Campo Uniforme *)

(* Energia potencial do dipolo: U(theta) = -p E cos(theta) *)
u[th_] := -Cos[th];

(* Pontos de equilíbrio *)
uEstavel = u[0];      (* theta = 0,  p paralelo a E *)
uInstavel = u[Pi];    (* theta = pi, p antiparalelo a E *)

(* Resultado *)
Print["torque em theta = 90 graus: p E sin = 1; U(0) = ", uEstavel,
  " (mínimo), U(pi) = ", uInstavel, " (máximo)"];

(* Gráfico *)
Plot[u[th], {th, -Pi, Pi},
 PlotStyle -> {RGBColor[0.059, 0.102, 0.141], Thickness[0.006]},
 Epilog -> {
   RGBColor[0.294, 0.431, 0.502], PointSize[0.02], Point[{0, uEstavel}],
   Text["estável (p || E)", {0.3, -0.9}],
   RGBColor[0.878, 0.478, 0.122], Point[{-Pi, uInstavel}], Point[{Pi, uInstavel}],
   Text["instável (p antiparalelo)", {-2.2, 0.85}]
 },
 AxesLabel -> {"\[Theta] (rad)", "U / pE"}, GridLines -> Automatic]
