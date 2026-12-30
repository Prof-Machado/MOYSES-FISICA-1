(* Problema 10.16 - Atração de um Fio Retilíneo *)

(* Dados *)
G = 1.0; m = 1.0; M = 1.0; L = 2.0; D = 3.0;

(* Cálculo *)
F = Integrate[G*m*M/L/x^2, {x, D - L, D}];

(* Resultado *)
Print["F = ", N[F, 7], "; GmM/(D(D-L)) = ", N[G*m*M/(D*(D - L)), 7]];
