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

    public virtual void Drive()
    {
        fuel -= 5;
        Console.WriteLine("Vehicle is moving...");
    }

    public virtual void ShowInfo()
    {
        Console.WriteLine($"Speed: {speed} km/h, Fuel: {fuel} L");
    }
}

class Truck : Vehicle
{
    private int cargoWeight;

    public Truck(int speed, int fuel, int cargoWeight) : base(speed, fuel)
    {
        this.cargoWeight = cargoWeight;
    }

    public override void Drive()
    {
        fuel -= 15;
        Console.WriteLine("Truck is moving with cargo...");
    }

    public override void ShowInfo()
    {
        Console.WriteLine($"Speed: {speed} km/h, Fuel: {fuel} L, Cargo Weight: {cargoWeight} kg");
    }
}

class Program
{
    static void Main()
    {
        Truck t = new Truck(90, 100, 5000);
        t.ShowInfo();
        t.Drive();
        t.ShowInfo();
    }
}




