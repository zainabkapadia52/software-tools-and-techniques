using System;

public class A
{
    public virtual void f1()
    {
        Console.WriteLine("f1");
    }
}

public class B : A
{
    public override void f1() => Console.WriteLine("f2");
}

class Program
{
    static int i = 0;
    public delegate void funcPtr();
    public event funcPtr handler;

    public void destroy()
    {
        if (i == 6)
            return;
        else
        {
            Console.WriteLine(i++);
            destroy();
        }
    }

    public static void Main(string[] args)
    {
        Program p = new Program();
        p.handler += new funcPtr((new A()).f1);
        p.handler += new funcPtr((new B()).f1);
        p.handler?.Invoke();
        p.handler -= new funcPtr((new B()).f1);
        p.handler -= new funcPtr((new A()).f1);
        p?.destroy(); // ?. operator is safe here
        p = null;
        i = -6;
        p?.destroy();
        (new Program())?.destroy();
    }
}

//output

// f1
// f2
// 0
// 1
// 2
// 3
// 4
// 5
// -6
// -5
// -4
// -3
// -2
// -1
// 0
// 1
// 2
// 3
// 4
// 5
