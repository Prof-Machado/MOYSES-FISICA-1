%% Problema 5.7 -- Bloco na Rampa com Atrito
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
g = 9.8; mu = 0.3; v0 = 5.0;
alfa = deg2rad(45);

%% Calculo
a_subida = g * (sin(alfa) + mu * cos(alfa));   % desaceleracao subindo
a_descida = g * (sin(alfa) - mu * cos(alfa));  % aceleracao descendo

d = v0^2 / (2 * a_subida);     % (a) distancia maxima
t_subida = v0 / a_subida;      % (b) tempo de subida
t_descida = sqrt(2 * d / a_descida); % (c) tempo de descida
v_final = a_descida * t_descida;     % (d) velocidade final

%% Resultado
fprintf('(a) distancia maxima = %.2f m\n', d);
fprintf('(b) tempo de subida  = %.2f s\n', t_subida);
fprintf('(c) tempo de descida = %.2f s\n', t_descida);
fprintf('(d) velocidade final = %.1f m/s\n', v_final);
