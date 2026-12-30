%% Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.22
%  Prótons No Campo Magnético

%% Dados
e = 1.602e-19; mp = 1.673e-27; v = 1e6; B = 0.01;

%% Cálculo
r = mp * v / (e * B);
x_final = 0.5;
y_final = -(r - sqrt(r^2 - x_final^2));

%% Resultado
fprintf('r = %.4f m\n', r);
fprintf('deflexão em x = %.1f m: %.2f cm\n', x_final, y_final * 100);
