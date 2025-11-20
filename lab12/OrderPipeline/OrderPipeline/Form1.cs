
using System;
using System.Windows.Forms;

namespace OrderPipeline
{
    public partial class Form1 : Form
    {
        private bool orderConfirmed = false;
        // ------------------ EVENTS ------------------
        // ------------------ EVENTS ------------------
        public event EventHandler<OrderEventArgs> OrderCreated;
        public event EventHandler OrderRejected;
        public event EventHandler<OrderEventArgs> OrderConfirmed;

        // Task 2 new event
        public event EventHandler<ShipEventArgs> OrderShipped;



        public Form1()
        {
            InitializeComponent();

            // SUBSCRIBE TO EVENTS
            OrderCreated += ValidateOrder;
            OrderCreated += DisplayOrderInfo;

            OrderRejected += ShowRejection;
            OrderConfirmed += ShowConfirmation;

            // Connect button click
            btnProcessOrder.Click += btnProcessOrder_Click;
        }

        // ------------------ BUTTON CLICK ------------------
        private void btnProcessOrder_Click(object sender, EventArgs e)
        {
            string customer = txtCustomer.Text;
            string product = comboProduct.Text;
            int qty = (int)numQty.Value;

            var args = new OrderEventArgs(customer, product, qty);

            // Raise the first event
            OrderCreated?.Invoke(this, args);
        }

        // ------------------ EVENT HANDLERS ------------------

        // 1. VALIDATE ORDER
        private void ValidateOrder(object sender, OrderEventArgs e)
        {
            if (e.Quantity <= 0)
            {
                lblStatus.Text = "Validated: FAILED";
                OrderRejected?.Invoke(this, EventArgs.Empty);
                return;
            }

            lblStatus.Text = "Validated";
            OrderConfirmed?.Invoke(this, e); // Chain next event
        }

        // 2. SHOW ORDER SUMMARY
        private void DisplayOrderInfo(object sender, OrderEventArgs e)
        {
            MessageBox.Show(
                $"Customer: {e.Customer}\nProduct: {e.Product}\nQuantity: {e.Quantity}",
                "Order Created");
        }

        // 3. REJECTION HANDLER
        private void ShowRejection(object sender, EventArgs e)
        {
            lblStatus.Text = "Order Invalid – Please retry";
            orderConfirmed = false;
        }

        // 4. CONFIRMATION HANDLER
        private void ShowConfirmation(object sender, OrderEventArgs e)
        {
            lblStatus.Text = $"Order Processed for {e.Customer}";
            orderConfirmed = true;
        }
        private void ShowDispatch(object sender, ShipEventArgs e)
        {
            lblStatus.Text = $"Product dispatched: {e.Product}";
        }

        private void NotifyCourier(object sender, ShipEventArgs e)
        {
            if (e.Express)
            {
                MessageBox.Show("Express delivery initiated!");
            }
        }

        private void btnShipOrder_Click(object sender, EventArgs e)
        {
            // shipping allowed ONLY if order previously confirmed
            if (!orderConfirmed)
            {
                MessageBox.Show("Cannot ship! No confirmed order found.");
                return;
            }

            string product = comboProduct.Text;
            bool express = CheckBox.Checked;

            var shipArgs = new ShipEventArgs(product, express);

            // ---------- DYNAMIC SUBSCRIBER MANAGEMENT ----------
            // This must happen BEFORE raising the event

            if (CheckBox.Checked)
                OrderShipped += NotifyCourier;
            else
                OrderShipped -= NotifyCourier;

            // Always subscribe ShowDispatch (static subscriber)
            OrderShipped += ShowDispatch;

            // ---------- RAISE THE SHIPPING EVENT ----------
            OrderShipped?.Invoke(this, shipArgs);
        }



    }
}


