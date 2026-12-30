(* Problema 12.19 - O Pião Cônico *)

(* Dados *)
M = 0.3; R = 0.04; h = 0.12; g = 9.8; w = 300.0;
theta = 30 Degree;

(* Cálculo *)
zcmH = Integrate[z^3, {z, 0, h}]/Integrate[z^2, {z, 0, h}]/h // Simplify;
Omega = 5 g h/(2 w R^2);
F = (3/4) M Omega^2 h Sin[theta];

(* Resultado *)
Print["(a) z_cm/h = ", N[zcmH, 4]];
Print["(d) Omega = ", N[Omega, 3], " rad/s; F = ", N[F, 3], " N"];
