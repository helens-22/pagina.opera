import { Routes } from '@angular/router';
import { Conciertos } from './conciertos/conciertos';
import { DetallesConcierto } from './detalles-concierto/detalles-concierto';
import { RegistroReserva } from './registro-reserva/registro-reserva';

export const routes: Routes = [
    { path : "conciertos" , component: Conciertos } ,
    { path : "detalles-concierto/:id" , component : DetallesConcierto },
    { path : "registro-reserva/:id" , component : RegistroReserva }
];
