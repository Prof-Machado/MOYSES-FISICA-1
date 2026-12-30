(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.5 *)
(* Conta no Aro *)

(* Dados *)
g = 9.8; R = 0.5; angulos = {30, 90, 180};

(* Cálculo e Resultado *)
(* (a) o trabalho da força normal é nulo: N é sempre perpendicular ao deslocamento *)
(* (b) v_B = Sqrt[2 g R (1 - Cos[theta])] *)
Print["(a) W_N = 0 (normal sempre perpendicular ao deslocamento)"];
Do[
  v = Sqrt[2*g*R*(1 - Cos[theta*Degree])];
  Print["theta = ", theta, " graus: v = ", N[v, 4], " m/s (R = ", R, " m)"],
  {theta, angulos}
]
