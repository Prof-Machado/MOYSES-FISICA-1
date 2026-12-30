(* Problema 4.11 -- Bloco Puxado Por Corda Com Massa *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
F = 10.0; M = 5.0;
massas = {1.0, 0.1, 0.001};

(* Calculo e resultado *)
Do[
  a = F/(M + m); T = F M/(M + m);
  Print["m = ", m, ": a = ", NumberForm[a, {6, 4}], ", T = ", NumberForm[T, {6, 4}],
    "  (F = ", F, ")"],
  {m, massas}
];
