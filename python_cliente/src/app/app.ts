import { Component, inject, signal } from '@angular/core';
import { Router, RouterLink, RouterOutlet } from '@angular/router';

@Component({
  imports: [RouterLink, RouterOutlet],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  
  //navegar directamente al componente conciertos
  router:Router = inject(Router)

  ngOnInit(){
    this.router.navigate(["conciertos"])
  }

}
