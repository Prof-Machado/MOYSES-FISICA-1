(* Dados *)
(* Três pares (a, b) de exemplo, cada b escalado para |b| = |a|. *)
aExemplos = {{1.2, -0.5}, {-0.8, 1.5}, {2.0, 0.3}};
bExemplos = {{-0.3, 1.0}, {1.5, 0.8}, {-0.3, -2.0}};

(* Cálculo e Resultado *)
(* (a+b)·(a-b) = |a|^2 - |b|^2 = 0 sempre que |a| = |b|, logo o ângulo é 90°. *)
Do[
  a = aExemplos[[k]];
  b = bExemplos[[k]] Norm[a] / Norm[bExemplos[[k]]];
  cosang = (a + b).(a - b) / (Norm[a + b] Norm[a - b]);
  Print["angulo = ", N[ArcCos[cosang]*180/Pi, 6], " graus"],
  {k, 1, Length[aExemplos]}
]
