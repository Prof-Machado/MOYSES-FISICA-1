(* Problema 10.17 - Atração de um Anel *)

(* Dados *)
G = 1.0; m = 1.0; M = 1.0; a = 1.0;
Dt = 1.3;
n = 20000;

(* Cálculo: soma dos elementos do anel vs. fórmula fechada *)
dF = G*m*(M/n)*Dt/(a^2 + Dt^2)^1.5;
soma = dF*n;
formula = G*m*M*Dt/(a^2 + Dt^2)^1.5;

fFunc[x_] := G*m*M*x/(a^2 + x^2)^1.5;
xMax = x /. First[Solve[D[fFunc[x], x] == 0 && x > 0, x, Reals]];

(* Resultado *)
Print["D = 1,3a: soma dos elementos = ", N[soma, 7], "; fórmula = ", N[formula, 7]];
Print["máximo em D = a/sqrt2 = ", N[xMax, 4]];
