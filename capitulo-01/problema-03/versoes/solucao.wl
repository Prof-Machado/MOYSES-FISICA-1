(* Problema 1.3 - Divida externa em notas de R$ 1,00 *)

(* Dados *)
dividaUsd = 230*^9;  (* dolares *)
cambio = 3.0;        (* R$/US$ *)
c = 0.14; l = 0.065; e = 1*^-4;  (* m, dimensoes de uma nota *)

(* Calculo *)
n = dividaUsd * cambio;   (* numero de notas *)
v = n * c * l * e;        (* m^3 *)
h = n * e;                 (* m, altura se empilhadas *)

(* Resultado *)
Print["N = ", ScientificForm[N[n], 2], " notas"];
Print["V = ", ScientificForm[N[v], 2], " m^3 (cubo de ", N[v^(1/3), 2], " m de lado)"];
Print["h = ", ScientificForm[N[h], 2], " m = ", ScientificForm[N[h/1000], 1], " km"];
