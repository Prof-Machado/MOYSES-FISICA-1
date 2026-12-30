(* Problema 7.15 - O Vagão no Plano Inclinado *)

(* Dados *)
g = 9.8;
m1 = 4000.0; m2 = 500.0;
mu = 0.5;
v1 = 4.5/3.6;
a = 45*Degree;

(* Cálculo *)
F = m1*g*Sin[a] - mu*m1*g*Cos[a] - 2*m2*g;
K = 0.5*m1*v1^2 + 0.5*m2*(2*v1)^2;
s1 = K/F;

(* Resultado *)
Print["força líquida por metro = ", NumberForm[N[F], {5, 1}], " N; energia cinética = ",
      NumberForm[N[K], {5, 1}], " J; s1 = ", NumberForm[N[s1], {4, 3}], " m"];
