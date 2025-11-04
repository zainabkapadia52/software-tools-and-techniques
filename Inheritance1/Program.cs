using System;

class Vehicle
{
    protected int speed;
    protected int fuel;

    public Vehicle(int speed, int fuel)
    {
        this.speed = speed;
        this.fuel = fuel;
    }

    public virtual void ShowInfo()
    {
        Console.WriteLine($"Speed: {speed} km/h, Fuel: {fuel} L");
    }

    public virtual void Drive()
    {
        fuel -= 5;
        Console.WriteLine("Vehicle is moving...");
    }

    static void Main(string[] args)
    {
        Vehicle v1 = new Vehicle(80, 50);
        v1.ShowInfo();
        v1.Drive();
        v1.ShowInfo();
    }
}





