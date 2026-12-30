(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) - Problema 9.18 *)
(* Identificando O Nucleo Alvo *)

(* Dados *)
k = 0.946;            (* v'/v observado, para deflexao de 60 graus *)
th = 60 Degree;

(* Calculo *)
a = 1 - k^2;
b = -(2 k^2 - k);
c = -(k^2 - k + 1);

A = (-b + Sqrt[b^2 - 4 a c])/(2 a);   (* A = M / m_p (razao de massas) *)
checa = (Cos[th] + Sqrt[A^2 - Sin[th]^2])/(1 + A);

(* Resultado *)
Print["A = ", N[A, 4]];
Print["confere: ", N[checa, 4], " (deve igualar k = ", k, ")"];
