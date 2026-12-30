(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.1 *)
(* Trabalho para Arrastar o Bloco *)

(* Dados *)
P = 100.0; mu = 0.4; l = 2.0; theta = 25 Degree;

(* Cálculo *)
F = mu*P/(Cos[theta] + mu*Sin[theta]);
W = F*l*Cos[theta];
Watrito = mu*(P - F*Sin[theta])*l;

(* Resultado *)
Print["F = ", N[F, 5], " N"];
Print["W = ", N[W, 5], " J"];
Print["W pela fórmula mu*P*l/(1+mu*Tan[theta]) = ", N[mu*P*l/(1 + mu*Tan[theta]), 5], " J"];
Print["Trabalho do atrito mu*N*l = ", N[Watrito, 5], " J (todo dissipado em calor)"];
