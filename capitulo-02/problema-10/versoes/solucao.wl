(* Problema 2.10 - O Trem Entre Duas Estacoes *)

(* Dados (exemplo numerico) *)
a = 1.0;
f = 2.0;
d = 1000.0;

(* Perfil triangular (acelera ate o meio, freia ate parar) *)
V = Sqrt[2 d a f/(a + f)];
T = V (1/a + 1/f);

(* Resultado *)
Print["exemplo a=", a, ", f=", f, ", d=", d, ": t_min = ", NumberForm[T, {10, 1}],
  " s = sqrt(2d(a+f)/(af)) = ", NumberForm[Sqrt[2 d (a + f)/(a f)], {10, 1}], " s"];
