(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.7 · O Pêndulo De Newton *)

(* Dados *)
v = 1.0;

(* Cálculo e Resultado *)
(* Para n' bolas saírem com velocidade comum v', a conservação de momento *)
(* e de energia cinética (nv = n'v', nv^2 = n'v'^2) só admite a solução trivial. *)
Do[
  Do[
    v2 = n*v/n2;
    If[Abs[n2*v2^2 - n*v^2] < 10^-12,
      Print["n = ", n, ": só n' = ", n2, " com v' = ", v2]],
    {n2, 1, 4}],
  {n, 1, 3}
]
Print["(a) nv = n'v', nv^2 = n'v'^2  =>  v' = v, n' = n"];
Print["(b) v1 + v2 = 2v, v1^2 + v2^2 = 2v^2  =>  v1 = v2 = v"];
