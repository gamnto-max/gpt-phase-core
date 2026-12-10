// Bloque V1
`timescale 1ns/1ps

module tb_qcore_octant;
    logic               clk = 1'b0;
    logic               rst_n = 1'b0;
    logic signed [31:0] u_raw = 32'sd0;
    logic signed [31:0] sin_q, cos_q;

    always #2 clk = ~clk;

    qcore_octant dut (
        .clk(clk), .rst_n(rst_n),
        .u_raw(u_raw),
        .sin_q(sin_q), .cos_q(cos_q)
    );
// Bloque V2
    initial begin
        repeat (2) @(posedge clk);
        rst_n = 1'b1;
        u_raw = 32'sd0;
        @(posedge clk); #1;
        if (sin_q !== 32'sd0 || cos_q !== 32'sd1073741824)
            $fatal(1, "u=0 mismatch: %0d %0d", sin_q, cos_q);
        u_raw = 32'sd536870912;
        @(posedge clk); #1;
        $display("u=0.5 sin=%0d cos=%0d", sin_q, cos_q);
        $finish;
    end
endmodule
