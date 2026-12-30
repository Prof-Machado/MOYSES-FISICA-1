(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) — Problema 8.10 *)
(* CM da Barra Dobrada *)

(* Dados (vértices da barra dobrada em três segmentos iguais, em metros) *)
pts = {{0, 0, 0}, {1, 0, 0}, {1, 1, 0}, {1, 1, 1}};

(* Cálculo (centro de massa de cada segmento, depois média dos três) *)
pontosMedios = (Most[pts] + Rest[pts]) / 2;
cm = Mean[pontosMedios];

(* Resultado *)
Print["CM = ", N[cm, 4], " m"];
