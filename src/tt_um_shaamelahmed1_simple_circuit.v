
`default_nettype none

module tt_um_shaamelahmed1_simple_circuit (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire ena,
    input  wire clk,
    input  wire rst_n
);

    wire A = ui_in[0];
    wire B = ui_in[1];
    wire C = ui_in[2];

    wire e, x, y;

    and g1(e, A, B);
    not g2(y, C);
    or  g3(x, e, y);

    assign uo_out[0] = x;
    assign uo_out[1] = y;
    assign uo_out[7:2] = 6'b0;

    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0;

    wire _unused = &{ena, clk, rst_n,
                     ui_in[7:3], uio_in, 1'b0};

endmodule
