(* Problema 6.8 - Potencial Cubico *)

(* Calculo *)
Um = 100 (2/3)^2 - 100 (2/3)^3;
Ulow = 100/9 + 100/27;

(* Resultado *)
Print["U(2/3) = ", N[Um, 4], " J"];
Print["U(-1/3) = ", N[Ulow, 4], " J"];
