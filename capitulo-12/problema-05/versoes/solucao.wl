(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.5 *)
(* Cone em Torno do Eixo *)

(* Dados *)
R = 1.0; h = 2.0;
rho[z_] := R z / h;
dm[z_] := Pi rho[z]^2;

(* Integração analítica ao longo do eixo z *)
M = Integrate[dm[z], {z, 0, h}];
I = Integrate[(1/2) rho[z]^2 dm[z], {z, 0, h}];

(* Resultado *)
Print["I/(M R^2) = ", N[I/(M R^2), 5], "; 3/10 = ", N[3/10]];
Print["I = Integral[(1/2) rho^2 dm] = (3/10) M R^2"];
