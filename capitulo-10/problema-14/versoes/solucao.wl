(* Problema 10.14 - Esfera com Cavidade *)

(* Dados (unidades com rho*G = 1): esfera cheia R menos esfera -a em (d,0) *)
R = 1.0; a = 0.35; d = 0.45;
k = 4/3 * Pi;

(* Cálculo: campo de uma esfera uniforme (centro c, raio rr, sinal s) *)
campoEsfera[p_, c_, s_, rr_] := Module[{v, n},
  v = p - c; n = Norm[v];
  If[n <= rr, -s*k*v, -s*k*v*rr^3/n^3]
];

(* Amostragem de pontos dentro da cavidade (deve dar sempre (-k*d, 0)) *)
amostra = Table[
  p = {d + 0.2*Cos[t], 0.2*Sin[t]};
  campoEsfera[p, {0, 0}, 1, R] + campoEsfera[p, {d, 0}, -1, a],
  {t, Subdivide[0, 6, 6]}
];

(* Resultado *)
Print["campo esperado na cavidade: (", N[-k*d, 5], ", 0)"];
Print["primeiros 3 pontos amostrados: ", N[amostra[[1 ;; 3]], 5]];
