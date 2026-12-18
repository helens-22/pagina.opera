import { Component, inject, signal } from '@angular/core';
import { Concierto } from '../model/concierto';
import { ServicioConciertos } from '../servicio-conciertos';
import { Router } from '@angular/router';
import { FechaOperaPipe } from '../model/fecha-opera.pipe';

@Component({
  imports: [FechaOperaPipe],
  selector: 'app-conciertos',
  styleUrl: './conciertos.css',
  templateUrl: './conciertos.html',
})
export class Conciertos {

  conciertos = signal<Concierto[]>([])
  servicioConciertos:ServicioConciertos = inject(ServicioConciertos)
  router:Router = inject(Router)

  ngOnInit():void{
    this.servicioConciertos.obtenerConciertos().subscribe( 
      res => this.procesarRespuestaConciertos(res) )
  }

  procesarRespuestaConciertos(res:Concierto[]){
    //alert("respuesta recibida, mira la consola")
    console.log(res)
    this.conciertos.set(res)
  }

  mostrarDetalles(c:Concierto){
    alert("mostar detalles del concierto de id: " + c.id)
    //navegar al componente detalles y darla la id que queremos mostrar
    this.router.navigate([ "detalles-concierto", c.id ])
    //this.servicioConciertos.obtenerDetallesConcierto(c.id).subscribe(
    //  res => this.mostrarDetallesConcierto(res))
  }


}
