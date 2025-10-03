using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace version_c__ejer2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Random rnd = new Random();
            int secreto = rnd.Next(1,21);
            int intentos = 3;

            Console.WriteLine("*************************************************");
            Console.WriteLine("*        Bienvenidos al Juego Adivinador        *");
            Console.WriteLine("*                                               *");
            Console.WriteLine("*  1.Ud. debe adivinar el numero entre 1 y 20   *");
            Console.WriteLine("*           2.Ud.tiene 3 intentos               *");
            Console.WriteLine("*    3.Se le dara una pista por cada falla      *");
            Console.WriteLine("*************************************************");

            do
            {
                Console.WriteLine("\nIngrese numero: ");
                int numero = int.Parse(Console.ReadLine());

                if(numero == secreto)
                {
                    Console.WriteLine("\nAdivinaste felicidades kchudo");
                    return;
                }
                else
                {
                    intentos--;
                    if(numero<secreto)
                        Console.WriteLine($"Pista: El numero es mayor.Le quedan {intentos} intentos");
                    else
                        Console.WriteLine($"Pista: El numero es menor.Le quedan {intentos} intentos");
                }

            } while (intentos>0);
            Console.WriteLine("\nNo lo lograste kchudo", secreto);
        }
    }
}
