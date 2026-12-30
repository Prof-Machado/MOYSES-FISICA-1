(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.8 *)
(* O Alçapão que Cai *)

(* Dados *)
g = 9.8; a = 0.8;

(* Conservação de energia: M g a/2 = (1/2)(1/3 M a^2) omega^2 *)
omega = Sqrt[3 g/a];

(* Conferência energética *)
EPotencial = g a/2;
ECinetica = a^2 omega^2/6;

(* Resultado *)
Print["a = ", a, " m: omega = ", N[omega, 4], " rad/s; energia: ", N[EPotencial, 5], " = ", N[ECinetica, 5]];
Print["M g (a/2) = (1/2)(1/3 M a^2) omega^2 => omega = Sqrt[3g/a]"];
