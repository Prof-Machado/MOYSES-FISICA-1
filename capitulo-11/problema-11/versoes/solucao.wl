(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) - Problema 11.11 - O momento angular da roda *)

(* Dados *)
M = 20.0; R = 50.0; v = 20.0; I0 = 1.2; a = 0.3; (* I0: evita conflito com a unidade imaginária I *)

(* Cálculo *)
Lint = I0 v/a;
Lorb = M v R;
Ltotal = Sqrt[Lint^2 + Lorb^2];
theta = ArcTan[I0/(M R a)] 180/Pi;

(* Resultado *)
Print["interno = ", NumberForm[Lint, {3, 1}], "; orbital = ", NumberForm[Lorb, {5, 0}],
  "; total = ", NumberForm[Ltotal, {6, 1}], "; theta = ", NumberForm[theta, {5, 3}], " graus"];
