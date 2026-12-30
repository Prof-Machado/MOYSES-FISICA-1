(* Problema 13.6 - O bloco na cunha acelerada *)

(* Dados *)
g = 9.8;
theta = 30 Degree;
mu = 0.2;

(* Calculo *)
A = g (Tan[theta] + mu)/(1 - mu Tan[theta]);

(* Resultado *)
Print["theta = 30, mu = 0.2: A = ", NumberForm[N[A], {3, 2}], " m/s^2"];
