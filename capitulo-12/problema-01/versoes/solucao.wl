(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.1 *)
(* Teorema dos Eixos Perpendiculares *)

(* Amostragem da placa irregular *)
SeedRandom[5];
n = 200000;
pts = RandomReal[{-1, 1}, {n, 2}];
dentro = Select[pts, (#[[1]]^2/1 + #[[2]]^2/0.3 < 1 || #[[1]] > 0.5) &];
x = dentro[[All, 1]]; y = dentro[[All, 2]];

(* Momentos de inércia por unidade de massa *)
dm = 1/Length[x];
Ix = Total[y^2] dm;
Iy = Total[x^2] dm;
Iz = Total[x^2 + y^2] dm;

(* Resultado *)
Print["placa irregular: Ix = ", N[Ix, 5], ", Iy = ", N[Iy, 5],
      ", Ix + Iy = ", N[Ix + Iy, 5], ", Iz = ", N[Iz, 5]];
Print["Iz = Ix + Iy (teorema dos eixos perpendiculares)"];
