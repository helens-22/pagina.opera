import { inject, Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { Concierto } from './model/concierto';
import { HttpClient } from '@angular/common/http';
import { Reserva } from './model/reserva';

@Injectable({ providedIn: 'root' })
export class ServicioConciertos {

    servidor_pythonanywhere:string = "/"
    servidor_local = "/server/"

    //segun donde estemos pues habra que asignar
    //la ruta del servidor correspondiente
    servidor:string = this.servidor_local

    http:HttpClient = inject(HttpClient) //lo mismo que pedirlo en el constructor

    obtenerConciertos():Observable<Concierto[]>{
        return this.http.get<Concierto[]>(this.servidor + "rest/obtener-conciertos")
    }

    obtenerDetallesConcierto(id:number):Observable<Concierto>{
        return this.http.get<Concierto>(
            this.servidor + "rest/obtener-detalles-concierto?id=" + id
        )
    }

    registrarReserva(reserva: Reserva, id_concierto: number): Observable<string> {
        return this.http.post<string>(
            this.servidor + "rest/registrar-reserva-concierto",
            { id_concierto, reserva }
        )
    }

}
