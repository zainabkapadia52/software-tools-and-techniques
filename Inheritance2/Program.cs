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
}

class Car : Vehicle
{
    private int passengers;

    public Car(int speed, int fuel, int passengers) : base(speed, fuel)
    {
        this.passengers = passengers;
    }

    public override void Drive()
    {
        fuel -= 10;
        Console.WriteLine("Car is moving with passengers...");
    }

    public override void ShowInfo()
    {
        Console.WriteLine($"Speed: {speed} km/h, Fuel: {fuel} L, Passengers: {passengers}");
    }
}

class Program
{
    static void Main(string[] args)
    {
        Vehicle v1 = new Vehicle(80, 50);
        v1.ShowInfo();
        v1.Drive();
        v1.ShowInfo();

        Console.WriteLine();

        Car c1 = new Car(120, 60, 4);
        c1.ShowInfo();
        c1.Drive();
        c1.ShowInfo();
    }
}




