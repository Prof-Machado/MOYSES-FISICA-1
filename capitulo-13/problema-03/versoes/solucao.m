%% Problema 13.3 - A bola no caminhao

%% Dados
A = 3.0; g = 9.8; v = 8.0;

%% Calculo
th = atan(A/g);
tFinal = 2*v/hypot(A, g);
xFinal = v*sin(th)*tFinal - A*tFinal^2/2;
yFinal = v*cos(th)*tFinal - g*tFinal^2/2;

%% Resultado
fprintf('theta = %.1f graus\n', rad2deg(th));
fprintf('retorno: x = %.2e, y = %.2e\n', xFinal, yFinal);
