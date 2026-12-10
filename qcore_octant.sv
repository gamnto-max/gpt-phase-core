// Bloque V1
`timescale 1ns/1ps

module qcore_octant (
    input  logic               clk,
    input  logic               rst_n,
    input  logic signed [31:0] u_raw,
    output logic signed [31:0] sin_q,
    output logic signed [31:0] cos_q
);
    localparam logic signed [31:0] SCALE = 32'sd1073741824;
    localparam logic signed [31:0] C3 = -32'sd178956971;
    localparam logic signed [31:0] C5 = 32'sd8947849;
    localparam logic signed [31:0] C7 = -32'sd213044;
    localparam logic signed [31:0] C9 = 32'sd2959;
    localparam logic signed [31:0] D2 = -32'sd536870912;
    localparam logic signed [31:0] D4 = 32'sd44739243;
    localparam logic signed [31:0] D6 = -32'sd1491308;
    localparam logic signed [31:0] D8 = 32'sd26631;
    localparam logic signed [31:0] D10 = -32'sd296;
// Bloque V2
    function automatic logic signed [31:0] qmul(
        input logic signed [31:0] a,
        input logic signed [31:0] b
    );
        logic signed [63:0] prod, mag;
        prod = 64'(a) * 64'(b);
        if (prod >= 0)
            return 32'((prod + 64'sd536870912) >>> 30);
        mag = -prod;
        return -32'((mag + 64'sd536870912) >>> 30);
    endfunction
// Bloque V3
    logic signed [31:0] u2, sp, cp, nxt_s, nxt_c;
    always_comb begin
        u2 = qmul(u_raw, u_raw);
        sp = C5 + qmul(u2, C7 + qmul(u2, C9));
        sp = C3 + qmul(u2, sp);
        nxt_s = u_raw + qmul(u_raw, qmul(u2, sp));
        cp = D6 + qmul(u2, D8 + qmul(u2, D10));
        cp = D2 + qmul(u2, D4 + qmul(u2, cp));
        nxt_c = SCALE + qmul(u2, cp);
    end
// Bloque V4
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            sin_q <= 32'sd0;
            cos_q <= SCALE;
        end else begin
            sin_q <= nxt_s;
            cos_q <= nxt_c;
        end
    end
endmodule
