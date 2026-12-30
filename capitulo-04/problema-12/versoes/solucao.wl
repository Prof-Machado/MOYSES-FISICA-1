(* Problema 4.12 -- Disco Puxado Por Um Peso *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; m = 1.0;
massasPendentes = {0.5, 0.05, 0.005};

(* Calculo e resultado *)
Do[
  a = mp g/(m + mp); T = m a;
  Print["m' = ", mp, ": a = ", NumberForm[a, {7, 5}], " (aprox ", NumberForm[mp/m*g, {7, 5}],
    "), T = ", NumberForm[T, {7, 5}], " (peso ", NumberForm[mp*g, {7, 5}], ")"],
  {mp, massasPendentes}
];
