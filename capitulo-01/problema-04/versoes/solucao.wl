(* Problema 1.4 - Gotas de chuva em 1 km^2 *)

(* Dados *)
v = 1*^6 * 1*^-2;  (* m^3 de agua (1 km^2 x 1 cm de chuva) *)
d = 2*^-3;         (* m, diametro de uma gota *)

(* Calculo *)
vGota = Pi * d^3 / 6;   (* m^3, volume de uma gota *)
n = v / vGota;

(* Resultado *)
Print["V = ", ScientificForm[N[v], 1], " m^3, gota v = ", ScientificForm[N[vGota], 2], " m^3"];
Print["N = ", ScientificForm[N[n], 2], " gotas (ordem de grandeza 10^12)"];
