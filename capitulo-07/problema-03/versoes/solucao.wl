(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.3 *)
(* Soma e Diferença de Mesmo Módulo *)

(* Dados *)
a = {2.0, 1.0}; b = {-1.0, 2.0};

(* Cálculo *)
normaSoma = Norm[a + b];
normaDif = Norm[a - b];
produto = a.b;

(* Resultado *)
Print["|a+b| = ", N[normaSoma, 5]];
Print["|a-b| = ", N[normaDif, 5]];
Print["a . b = ", N[produto, 5]];
Print["|a+b|^2 - |a-b|^2 = 4(a.b) = 0 => ângulo entre a e b = 90 graus"];
