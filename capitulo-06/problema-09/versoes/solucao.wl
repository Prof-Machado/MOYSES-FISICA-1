(* Problema 6.9 - Duas Laminas e uma Mola *)

(* Dados (exemplo numerico) *)
m = 0.1;
g = 9.8;
k = 50.0;

(* Calculo *)
compressao = m g/k;
x = 2 m g/k;
alongamento = x - compressao;
forca = k alongamento;

(* Resultado *)
Print["compressao = ", N[compressao, 3], " m"];
Print["x_min = ", N[x, 3], " m"];
Print["alongamento no topo = ", N[alongamento, 3], " m -> forca ", N[forca, 3], " N = mg = ", N[m g, 3], " N"];
