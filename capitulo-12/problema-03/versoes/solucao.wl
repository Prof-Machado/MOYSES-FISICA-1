(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.3 *)
(* Anel Circular (Lâmina) *)

(* Dados *)
r1 = 0.4; r2 = 1.0;

(* Integração analítica: M e Iz do anel *)
M = Integrate[2 Pi r, {r, r1, r2}];
Iz = Integrate[2 Pi r r^2, {r, r1, r2}];

(* Resultado *)
Print["Iz/M = ", N[Iz/M, 5], "; (r1^2+r2^2)/2 = ", N[(r1^2 + r2^2)/2, 5]];

(* Tabela de casos particulares *)
Print[Grid[{
  {"caso", "eixo perpendicular", "diâmetro"},
  {"anel", "M(r1²+r2²)/2", "M(r1²+r2²)/4"},
  {"disco (r1=0)", "MR²/2", "MR²/4"},
  {"aro (r1=r2)", "MR²", "MR²/2"}
}, Frame -> All]];
