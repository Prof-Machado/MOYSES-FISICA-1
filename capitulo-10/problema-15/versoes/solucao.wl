(* Problema 10.15 - Energia Própria de uma Esfera *)

(* Dados *)
G = 1.0; M = 1.0; R = 1.0;

(* Cálculo *)
U = Integrate[-3*G*M^2/R^6 * r^4, {r, 0, R}];

(* Resultado *)
Print["U = ", N[U, 7], "; -3/5 = ", N[-3/5, 7]];
