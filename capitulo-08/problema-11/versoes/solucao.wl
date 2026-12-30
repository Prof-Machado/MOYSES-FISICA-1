(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.11 · CM da placa OABCD *)

(* Dados *)
O = {0, 0}; A = {1, 0}; B = {1, 1}; C = {0.5, 0.5}; D = {0, 1};

(* Cálculo (a) — média dos CMs dos 3 triângulos *)
tri = {{O, A, C}, {A, B, C}, {O, C, D}};
ra = Mean[Mean /@ tri];

(* Cálculo (b) — placa cheia menos o triângulo removido *)
rCheio = {0.5, 0.5};
rBCD = Mean[{B, C, D}];
rb = (1*rCheio - 0.25*rBCD)/0.75;

(* Resultado *)
Print["(a) CM = ", ra];
Print["(b) CM = ", rb];
Print["7/18 = ", N[7/18]];
