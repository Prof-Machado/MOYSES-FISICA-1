(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.12 *)
(* Disco no Plano Puxado por Fita *)

(* Dados *)
m = 2.0; mp = 1.5; th = 25 Degree; g = 9.8;

(* (a) aceleração do sistema (disco rola sem deslizar, puxado por massa mp) *)
a = g (mp - m/2 Sin[th])/(mp + 3 m/8);

(* (b) tração na fita que liga as massas *)
T = mp (g - a);

(* Fórmula fechada para conferência de T *)
TFormula = m mp g (3/4 + Sin[th])/(2 mp + 3/4 m);

(* Força de atrito no disco e conferência da equação de translação *)
f = T - m a/4;
residuo = T + f - m g Sin[th];
ladoDireito = m a/2;

(* Resultado *)
Print["(a) a = ", N[a, 5]];
Print["(b) T = ", N[T, 5], " (fórmula ", N[TFormula, 5], ")"];
Print["confere translação: ", N[residuo, 5], " = ", N[ladoDireito, 5]];
