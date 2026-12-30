(* Problema 6.1 - Martelo e Prego pela Energia *)

(* Dados *)
M = 0.5;
g = 9.8;
v = 5.0;
l = 0.01;

(* Calculo *)
h = v^2/(2 g);
F = 0.5 M v^2/l;

(* Resultado *)
Print["h = ", N[h, 4], " m"];
Print["F/(Mg) = ", N[F/(M g), 4], " = h/l = ", N[h/l, 4]];
