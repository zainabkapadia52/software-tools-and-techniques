namespace observation32
{
    public class Program
    {
        public delegate void mydel();

        public static void Fun1()
        {
            Console.WriteLine("fun1()");
        }

        public static void Fun2()
        {
            Console.WriteLine("fun2()");
        }

        public static void Main()
        {
            mydel obj1 = Fun1;
            obj1 += Fun2;
            Console.WriteLine("run 1");
            obj1();

            mydel obj2 = Fun2;
            obj2 += Fun1;
            Console.WriteLine("run 2");
            obj2();
            obj2 -= Fun2;
            Console.WriteLine("run 3");
            obj2();
        }
    }
}


//output
// run 1
// fun1()
// fun2()
// run 2
// fun2()
// fun1()
// run 3
// fun1()