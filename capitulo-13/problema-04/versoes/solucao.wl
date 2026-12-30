(* Problema 13.4 - Balanca no elevador *)

(* Dados *)
g = 9.8;
leituraNormal = 100;
leituraObservada = 85;

(* Calculo *)
a = (leituraObservada - leituraNormal) g/leituraNormal;

(* Resultado *)
Print["a = ", NumberForm[N[a], {3, 2}], " m/s^2 (elevador freando ao subir)"];
