(* Problema 10.11 - Duas Esferas de Chumbo *)

(* Dados *)
G = 6.67*10^-11;
rho = 11300.0;
R = 0.5;

(* Cálculo *)
m = rho * 4/3 * Pi * R^3;
F = G*m^2/(2*R)^2;

(* Resultado *)
Print["m = ", N[m, 5], " kg"];
Print["F = ", ScientificForm[N[F], 3], " N = ", ScientificForm[N[F/9.8], 3], " kgf"];
