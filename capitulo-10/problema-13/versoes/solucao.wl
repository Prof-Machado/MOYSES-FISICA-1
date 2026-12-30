(* Problema 10.13 - Campo Dentro de uma Camada Esférica *)

(* Dados (unidades com rho*G = 1) *)
a = 1.0;
k = 4/3 * Pi;
r = 1.05 * a;

(* Cálculo *)
gExato = k*(r - a^3/r^2);
gLinear = 4*Pi*(r - a);

(* Resultado *)
Print["b = 1,05a: exato = ", N[gExato, 5], "; linear 4*pi*(r-a) = ", N[gLinear, 5]];
