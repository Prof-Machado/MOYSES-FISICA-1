(* Problema 10.8 - Três Massas num Triângulo *)

(* Dados *)
G = 1.0; m = 1.0; d = 1.0;
pts = d * {{0, 0}, {1, 0}, {0.5, Sqrt[3]/2}};
cm = Mean[pts];

(* Cálculo *)
F = Total[Table[
  v = pts[[k]] - pts[[1]];
  G*m*m*v/Norm[v]^3,
  {k, 2, 3}]];
r = Norm[pts[[1]] - cm];
omega = Sqrt[Norm[F]/(m*r)];
apontaCM = Chop[Norm[F/Norm[F] - (cm - pts[[1]])/r]] == 0;

(* Resultado *)
Print["|F| = ", N[Norm[F], 5], " (sqrt3 = ", N[Sqrt[3], 5], ")"];
Print["aponta para o CM: ", apontaCM, "; omega = ", N[omega, 5]];
