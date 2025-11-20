namespace OrderPipeline
{
    partial class Form1
    {
        /// <summary>
        ///  Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        ///  Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        ///  Required method for Designer support - do not modify
        ///  the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            txtCustomer = new TextBox();
            comboProduct = new ComboBox();
            numQty = new NumericUpDown();
            btnProcessOrder = new Button();
            lblStatus = new Label();
            CheckBox = new CheckBox();
            btnShipOrder = new Button();
            ((System.ComponentModel.ISupportInitialize)numQty).BeginInit();
            SuspendLayout();
            // 
            // txtCustomer
            // 
            txtCustomer.Location = new Point(77, 48);
            txtCustomer.Name = "txtCustomer";
            txtCustomer.Size = new Size(184, 23);
            txtCustomer.TabIndex = 0;
            // 
            // comboProduct
            // 
            comboProduct.FormattingEnabled = true;
            comboProduct.Items.AddRange(new object[] { "Laptop", "Mouse", "Keyboard" });
            comboProduct.Location = new Point(77, 167);
            comboProduct.Name = "comboProduct";
            comboProduct.Size = new Size(121, 23);
            comboProduct.TabIndex = 1;
            // 
            // numQty
            // 
            numQty.Location = new Point(77, 219);
            numQty.Name = "numQty";
            numQty.Size = new Size(120, 23);
            numQty.TabIndex = 2;
            // 
            // btnProcessOrder
            // 
            btnProcessOrder.Location = new Point(77, 104);
            btnProcessOrder.Name = "btnProcessOrder";
            btnProcessOrder.Size = new Size(75, 23);
            btnProcessOrder.TabIndex = 3;
            btnProcessOrder.Text = "Process Order";
            btnProcessOrder.UseVisualStyleBackColor = true;
            btnProcessOrder.Click += btnProcessOrder_Click;
            // 
            // lblStatus
            // 
            lblStatus.BackColor = SystemColors.ControlDark;
            lblStatus.Location = new Point(421, 192);
            lblStatus.Name = "lblStatus";
            lblStatus.Size = new Size(200, 15);
            lblStatus.TabIndex = 4;
            // 
            // CheckBox
            // 
            CheckBox.AutoSize = true;
            CheckBox.Location = new Point(77, 287);
            CheckBox.Name = "CheckBox";
            CheckBox.Size = new Size(111, 19);
            CheckBox.TabIndex = 5;
            CheckBox.Text = "Express Shpping";
            CheckBox.UseVisualStyleBackColor = true;
            // 
            // btnShipOrder
            // 
            btnShipOrder.Location = new Point(77, 343);
            btnShipOrder.Name = "btnShipOrder";
            btnShipOrder.Size = new Size(75, 23);
            btnShipOrder.TabIndex = 6;
            btnShipOrder.Text = "Ship Order";
            btnShipOrder.UseVisualStyleBackColor = true;
            btnShipOrder.Click += btnShipOrder_Click;
            // 
            // Form1
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            ClientSize = new Size(800, 450);
            Controls.Add(btnShipOrder);
            Controls.Add(CheckBox);
            Controls.Add(lblStatus);
            Controls.Add(btnProcessOrder);
            Controls.Add(numQty);
            Controls.Add(comboProduct);
            Controls.Add(txtCustomer);
            Name = "Form1";
            Text = "Form1";
            ((System.ComponentModel.ISupportInitialize)numQty).EndInit();
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private TextBox txtCustomer;
        private ComboBox comboProduct;
        private NumericUpDown numQty;
        private Button btnProcessOrder;
        private Label lblStatus;
        private CheckBox CheckBox;
        private Button btnShipOrder;
    }
}


