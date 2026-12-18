import { Component, inject, signal } from '@angular/core';
import { Concierto } from '../model/concierto';
import { ActivatedRoute, Router } from '@angular/router';
import { ServicioConciertos } from '../servicio-conciertos';
import { FechaOperaPipe } from '../model/fecha-opera.pipe';

@Component({
  imports: [FechaOperaPipe],
  selector: 'app-detalles-concierto',
  styleUrl: './detalles-concierto.css',
  templateUrl: './detalles-concierto.html',
})
export class DetallesConcierto {

  concierto = signal<Concierto>(new Concierto)
  id_concierto:number = -1

  activatedRoute:ActivatedRoute = inject(ActivatedRoute)
  servicioConciertos:ServicioConciertos = inject(ServicioConciertos)
  router:Router = inject(Router)

  ngOnInit(){
    this.id_concierto = Number(this.activatedRoute.snapshot.paramMap.get("id"))
    this.servicioConciertos.obtenerDetallesConcierto(this.id_concierto)
      .subscribe(res => this.concierto.set(res) )
  }  

  registrarReserva(id: number): void {
    this.router.navigate(["registro-reserva", id])
  }

  volver(): void {
    this.router.navigate(["conciertos"])
  }

}
