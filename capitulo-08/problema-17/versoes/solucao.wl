(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.17 · A Serpente Encantada *)

(* Dados *)
m = 1.0; l = 2.0; h = 0.6; g = 9.8;

(* Cálculo *)
Wintegral = Integrate[(m / l) * g * y, {y, 0, h}];
Wformula = m * g * h^2 / (2 * l);

(* Resultado *)
Print["integral = ", NumberForm[N[Wintegral], {10, 5}], " J; fórmula = ", NumberForm[N[Wformula], {10, 5}], " J"];
